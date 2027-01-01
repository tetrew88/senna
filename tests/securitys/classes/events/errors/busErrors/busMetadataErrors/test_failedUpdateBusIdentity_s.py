"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBusIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBusIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBusIdentity
    target = BusTarget()
