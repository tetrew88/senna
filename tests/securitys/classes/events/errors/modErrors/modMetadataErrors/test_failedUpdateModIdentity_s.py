"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModIdentity
    target = ModTarget()
