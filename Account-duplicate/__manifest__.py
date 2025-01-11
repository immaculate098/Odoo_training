{
    'name': 'Account Manager Extension',
    'version': '1.0',
    'summary': 'Extension to add a column to Account Manager',
    'description': 'Adds an additional column (Column 5) to the existing Account Manager module.',
    'author': 'immy',
    'depends': ['Account-manager'],  # Ensure this matches the technical name of the existing module
    'license': 'LGPL-3',  # Specify the license here
    'data': [
        # 'views/account_extension_view.xml',
    ],
    'installable': True,
    'application': False,
}
