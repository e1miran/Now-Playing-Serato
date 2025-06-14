""" tools for the upgrade tests """

import os
import subprocess
import sys


def reboot_macosx_prefs():
    ''' work around Mac OS X's preference caching '''
    if sys.platform == 'darwin':
        # Use pkill to kill cfprefsd processes for current user
        # This replaces psutil with standard Unix tools
        username = os.getenv('USER')
        if username:
            try:
                # More precise: kill only cfprefsd processes owned by current user
                subprocess.run(['pkill', '-u', username, 'cfprefsd'], 
                              check=False, 
                              capture_output=True)
            except FileNotFoundError:
                # pkill not available, skip cleanup
                pass
