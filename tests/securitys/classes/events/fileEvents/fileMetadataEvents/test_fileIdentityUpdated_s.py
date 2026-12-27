"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileIdentityUpdated
    target = FileTarget()
