"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModIdentity
    target = ModTarget()
