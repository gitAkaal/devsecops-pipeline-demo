# Data flow diagrams

What moves where in this project, and where trust changes hands. The apps are vulnerable on purpose, so the second diagram also shows what goes wrong.

**How to read them:** plain boxes are people or outside systems, rounded boxes are steps, and cylinders are stored data. Each outer box is a trust boundary: data that crosses its edge moves between places with different owners or different trust.

## 1. From a code change to evidence

```mermaid
flowchart LR
    dev["Developer"]

    subgraph github["GitHub repository"]
        code[("Source code<br/>and workflows")]
        alerts[("Code scanning<br/>alerts")]
        files[("Reports and packages<br/>of each run")]
    end

    subgraph runner["Temporary GitHub runner, deleted after the run"]
        tests(["Test and build<br/>both apps"])
        scan(["Scan code, packages<br/>and images"])
        attack(["Start both apps and<br/>attack them with ZAP"])
        release(["Build and sign<br/>a release candidate"])
        promote(["Check the checksum,<br/>simulate promotion"])
    end

    feeds["Package sites and<br/>vulnerability databases"]

    dev -->|"pull request or push"| code
    code --> tests
    code --> scan
    code -->|"started by hand"| attack
    code -->|"started by hand"| release
    feeds -->|"packages, known flaws"| tests
    feeds -->|"known flaws"| scan
    tests -->|"test results, packages"| files
    scan -->|"CodeQL results"| alerts
    scan -->|"reports, image contents list"| files
    attack -->|"ZAP reports"| files
    release -->|"candidate and checksum"| files
    files -->|"candidate and checksum"| promote
    alerts --> dev
    files --> dev
```

| Crossing | What could go wrong | What the workflows do |
|---|---|---|
| Pull request to runner | Code from a stranger runs in the pipeline | Read-only access by default. Extra rights are given only to the jobs that need them |
| Package sites to runner | A changed or harmful package or action | Actions are pinned to an exact commit. Dependabot proposes updates |
| Runner to stored files | A package is swapped between build and release | The promotion step checks the checksum, and the build gets a signed record of where it came from |

Nothing is deployed. Images are built and scanned on the runner and never published.

## 2. Inside the two vulnerable apps

Run them only in a closed lab. Docker Compose opens them to your own computer only, on `127.0.0.1`.

```mermaid
flowchart LR
    user["Anyone who can<br/>reach the app"]

    subgraph pybox["Python app, port 5000"]
        pylogin(["Login and<br/>profile pages"])
        pyping(["Ping page"])
        pydebug(["Debug page"])
        pydb[("SQLite<br/>database")]
    end

    subgraph javabox["Java app, port 8080"]
        jsearch(["User search"])
        jexec(["Run a command"])
        jfiles(["Upload and<br/>download files"])
        jdb[("H2 database<br/>in memory")]
        juploads[("/tmp/uploads")]
    end

    shell["Operating system<br/>of the container"]

    user -->|"name and password"| pylogin
    pylogin -->|"SQL built from<br/>what the user typed"| pydb
    user -->|"host name"| pyping
    pyping -->|"typed text, as a command"| shell
    pydebug -->|"environment settings"| user
    user -->|"search text"| jsearch
    jsearch -->|"SQL built from<br/>what the user typed"| jdb
    user -->|"command"| jexec
    jexec -->|"typed text, as a command"| shell
    user -->|"file and file name"| jfiles
    jfiles -->|"unchecked file"| juploads
```

| Flow | Weakness | How to fix it |
|---|---|---|
| Typed text to a database | SQL injection | Send the text as a parameter, never as part of the query |
| Typed text to the operating system | Command injection | Don't start a shell. Call a library, and accept only expected values |
| Uploaded file to disk | Any file, any name | Make up the file name yourself, check the type, and store it where it cannot run |
| Debug page to anyone | Settings and secrets leak | Remove the page, or keep it out of the released app |

The diagram shows the main flows, not every page. The [README](../README.md#what-is-vulnerable) lists the kinds of weakness in each app.
