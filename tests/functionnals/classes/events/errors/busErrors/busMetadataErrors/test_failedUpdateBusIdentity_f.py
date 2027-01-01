"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusIdentity
    target = BusTarget()
