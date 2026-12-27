"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostExpiredError
    target = HostTarget()
