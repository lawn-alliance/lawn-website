# Example plugin app for Alliance Auth - ASMEK Version

just throwing this at the top
this needs to be added to local.py
MIDDLEWARE += ["lawn_website.middleware.FrontpageHostMiddleware"]
FRONTPAGE_HOSTS = ["frontpage.localhost"]

you may have to figure out how to get your pc to route the addres properly
access it by using <http://frontpage.localhost:8000> in the browser

This is an example plugin app for [Alliance Auth](https://gitlab.com/allianceauth/allianceauth) (AA) that can be used as starting point to develop custom plugins.
It is a modified version of [allianceauth-example-plugin](https://gitlab.com/ErikKalkoken/allianceauth-example-plugin), that has been modified to hold our preffered setup.
The instructions have been modified to fit our use case.

## Features

- The plugin can be installed, upgraded (and removed) into an existing AA installation using PyInstaller.
- It has it's own menu item in the sidebar.
- It has one view that shows a panel and some text
- Comes with CI pipeline pre-configured

## How to use it

To use this example as basis for your own development just clone it on your dev machine.

You then should rename the app and then you can install it into your AA dev installation.

### Cloning from repo

For this app we are assuming that you have all your AA projects, your virtual environnement and your AA installation under one top folder (e.g. aa-dev).

This should look something like this:

```plain
aa-dev
|- venv/
|- myauth/
|- lawn_website
|- (other AA projects ...)

```

Then just cd into the top folder (e.g. aa-dev) and clone the repo. You can give the repo a new name right away (e.g. `allianceauth-your-app-name`).
You also want to create a new git repo for it. Finally, enable [pre-commit](https://pre-commit.com) to enable automatic code style checking.

```bash
git clone https://github.com/lawn-alliance/lawn-website.git
cd your-app-name
pre-commit install
npm install # installs dependencies for linting
```

## Installing into your dev AA

Once you have cloned or copied all files into place and finished renaming the app you are ready to install it to your dev AA instance.

Make sure you are in your venv and still in your app directory. Then install it with pip in editable mode:

```bash
make dev-install
```

Add your app to the Django project by adding the name of your app to INSTALLED_APPS in `settings/local.py`.

## Migrations

Migrations are made using make, inside the app directory

```bash
make migrations
```

Next perform migrations to add your model to the database:

```bash
make migrate
```

## Pre Commit and tests

Run pre commit prior to committing

you only need to install the first time

```bash
make pre-commit-install

make pre-commit-checks
```

you can run tox tests as follows

```bash
make tox-tests
```

## prep for release

This readme should be replaced with a proper readme like README2.md
