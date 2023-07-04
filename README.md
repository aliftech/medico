# About

As of my knowledge cutoff in September 2021, there is no specific AI weather application named "Medico" that can read weather information from photos. However, there are various AI-powered weather applications and services available that can provide weather information based on location, satellite data, and other sources.

These weather applications often utilize machine learning and computer vision techniques to analyze weather patterns and data. They can collect information from various sources such as weather stations, weather models, and satellite imagery to provide accurate forecasts and real-time weather updates.

While AI can be used to analyze images, such as satellite images, to infer weather conditions, the ability to extract weather information directly from a regular photo is not a widely available feature. The interpretation of weather conditions from a single photo can be challenging due to various factors like lighting conditions, perspective, and the presence of other objects.

It's possible that new developments have occurred since my last update, so it's worth exploring the latest advancements in AI and weather-related technologies to see if any new applications or services have been introduced.

## INSTALATION

To install this project, run the command bellow:

```bash
pip install -r requirements.txt
```

## **VIRTUAL ENVIRONTMENT**

## **Installing virtualenv**

virtualenv is used to manage Python packages for different projects. Using virtualenv allows you to avoid installing Python packages globally which could break system tools or other projects. You can install virtualenv using pip.

```bash
py -m pip install --user virtualenv
```

## **Creating a virtual environment**

venv (for Python 3) and virtualenv (for Python 2) allow you to manage separate package installations for different projects. They essentially allow you to create a “virtual” isolated Python installation and install packages into that virtual installation. When you switch projects, you can simply create a new virtual environment and not have to worry about breaking the packages installed in the other environments. It is always recommended to use a virtual environment while developing Python applications.

To create a virtual environment, go to your project’s directory and run venv. If you are using Python 2, replace venv with virtualenv in the below commands.

```bash
py -m venv env
```

## **Installing packages**

Now that you’re in your virtual environment you can install packages. Let’s install the Requests library from the Python Package Index (PyPI)

```bash
py -m pip install requests
```

### **ACTIVATE VIRTUAL ENVIRONTMENT**

Before you can start installing or using packages in your virtual environment you’ll need to activate it. Activating a virtual environment will put the virtual environment-specific python and pip executables into your shell’s PATH.

```bash
env/Scripts/activate
```

### **Leaving the virtual environment**

If you want to switch projects or otherwise leave your virtual environment, simply run:

```bash
deactivate
```

### **Installing packages**

Now that you’re in your virtual environment you can install packages. Let’s install the Requests library from the Python Package Index (PyPI):

```bash
py -m pip install requests
```

## Alembic

Alembic is a lightweight database migration tool for usage with the SQLAlchemy Database Toolkit for Python. For more detail, you can go to this <a href="https://alembic.sqlalchemy.org/en/latest/">page</a>.

### Initiation

```
alembic init alembic
```

### Create Table

```
alembic revision -m "create table table_name"
```

### Migrate

```
alembic upgrade head
```

## RUN PROJECT

To run the project write down the command bellow in your teminal:

```
uvicorn --reload your_main_file_name:app
```

example

```
uvicorn --reload main:app
```
