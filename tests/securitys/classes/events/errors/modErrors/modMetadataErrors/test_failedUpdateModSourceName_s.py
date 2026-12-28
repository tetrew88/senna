"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModSourceName
    target = ModTarget()
