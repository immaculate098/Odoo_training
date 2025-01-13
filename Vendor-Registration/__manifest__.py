{
    'name': 'Vendor Registration',
    'version': '1.0',
    'summary': 'Vendor Registration Form for Marketplace',
    'description': 'Custom module to register vendors in an online marketplace.',
    'author': 'immaculate',
    'depends': ['base', 'product'],  
    'license': 'LGPL-3',  # Specify the license here
    'data': [
        #  'security/ir.model.access.csv',
         'views/vendor_registration_view.xml',
    ],
    'installable': True,
    'application': False,
}
