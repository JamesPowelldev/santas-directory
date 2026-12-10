# Santa's Directory

Santa's Directory is a Christmas-themed management system written in Python.

I originally started this project to practise Python and object-oriented programming, but I plan to gradually expand it into a small ERP-style system for managing the North Pole.

The idea is to have different departments and user accounts that interact with one another, covering everything from children's Christmas wish lists to stock management, manufacturing and deliveries.

The project currently runs through the terminal, with plans to eventually move it over to a web application using Flask.

## Current features

- User login and registration
- Interactive menus
- CSV-based data storage
- Toy inventory management
- Adding and removing products
- Purchasing additional stock
- Automatic product ID generation
- Viewing Christmas wish lists

## Planned user roles

| Role | Purpose |
|---|---|
| Santa | Administrator with access to the entire system |
| Parent | Manage children and their Christmas wish lists |
| Child | Browse toys and submit Christmas wishes |
| Stores | Manage inventory, stock levels and incoming goods |
| Elf | Manufacture toys and complete production orders |
| Finance | Manage budgets, purchase orders and expenditure |
| Logistics | Manage packaging and deliveries |

Each role will have its own menu and permissions.

## Roadmap

### Inventory

- [x] View available products
- [x] Add new products
- [x] Purchase additional stock
- [x] Delete products
- [ ] Edit existing products
- [ ] Search for products
- [ ] Filter products by category
- [ ] Low-stock warnings
- [ ] Stock transaction history
- [ ] Total inventory valuation
- [ ] Supplier management

### User accounts

- [x] Basic login system
- [x] User registration
- [ ] Persistent user accounts
- [ ] Password hashing
- [ ] Role-based permissions
- [ ] Individual menus for each role
- [ ] Password changes
- [ ] Account management
- [ ] User activity logs

### Database

- [ ] Replace CSV files with SQLite
- [ ] Create relational database tables
- [ ] Establish relationships between users, products and orders
- [ ] Implement parameterised queries
- [ ] Database backups

### Christmas wishes

- [ ] Allow parents to register children
- [ ] Allow children to create and edit wish lists
- [ ] Allow parents to review and approve wishes
- [ ] Allow Santa to approve or reject requests
- [ ] Compare requested toys against available stock
- [ ] Reserve stock for approved wishes
- [ ] Automatically calculate stock shortages
- [ ] Allow children to write letters to Santa

### Manufacturing

- [ ] Create manufacturing orders
- [ ] Assign orders to elves
- [ ] Track production progress
- [ ] Manage material requirements
- [ ] Add completed toys to inventory

### Finance

- [ ] Introduce an annual Christmas budget
- [ ] Create purchase orders
- [ ] Purchase order approvals
- [ ] Supplier invoices
- [ ] Track spending across departments
- [ ] Financial reporting

### Logistics

- [ ] Manage presents awaiting delivery
- [ ] Packaging and dispatch
- [ ] Delivery tracking
- [ ] Sleigh management
- [ ] Reindeer management

### Web application

- [ ] Migrate the terminal application to Flask
- [ ] Create a web interface using HTML, CSS and JavaScript
- [ ] Create individual dashboards for each department
- [ ] Develop an API
- [ ] Internal messaging
- [ ] Notifications
- [ ] Central management dashboard for Santa

### General improvements

- [ ] Refactor existing code
- [ ] Improve error handling and input validation
- [ ] Separate business logic from the interface
- [ ] Implement automated testing
- [ ] Review application security
- [ ] Introduce GitHub Actions
- [ ] Docker support
- [ ] Deployment

## How the system should eventually work

A child submits a Christmas wish through their account. Their parent reviews the wish before it is sent to Santa for approval.

Once approved, Stores checks whether the requested toy is available. If it is, the stock is reserved. Otherwise, a purchase or manufacturing order is created.

Finance manages any associated costs, and Logistics handles packaging and delivery.

The goal is to have all departments connected rather than operating independently.

## Technologies

Currently using:

- Python
- CSV
- Git

Planning to use:

- SQLite
- Flask
- HTML and CSS
- JavaScript
- pytest
- Docker

## About development

This is a personal learning project that I work on alongside my programming studies. I'm using it to put what I've learned into practice and explore new areas of software development.

I also work in IT and have experience with ERP systems, which is partly what inspired the direction of this project.

There is no fixed release date. Features will be added as I progress, and parts of the application will likely be rewritten as I become more experienced.

All development tasks and planned features are tracked through GitHub Issues.

The project uses fictional data and is not intended to store real children's personal information.