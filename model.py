"""
Model module for hello-world application
"""


class Model:
    """Base model class for the application"""
    
    def __init__(self, name):
        """
        Initialize the model with a name
        
        Args:
            name (str): The name of the model
        """
        self.name = name
        self.data = {}
    
    def set_data(self, key, value):
        """
        Set data in the model
        
        Args:
            key (str): The key to store data under
            value: The value to store
        """
        self.data[key] = value
    
    def get_data(self, key):
        """
        Get data from the model
        
        Args:
            key (str): The key to retrieve data for
            
        Returns:
            The value associated with the key, or None if not found
        """
        return self.data.get(key)
    
    def __str__(self):
        """String representation of the model"""
        return f"Model(name={self.name}, data={self.data})"
