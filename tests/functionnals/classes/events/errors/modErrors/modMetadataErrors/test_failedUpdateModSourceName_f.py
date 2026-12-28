"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModSourceName
    target = ModTarget()
