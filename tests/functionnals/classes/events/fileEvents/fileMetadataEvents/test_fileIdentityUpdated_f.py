"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileIdentityUpdated
    target = FileTarget()
