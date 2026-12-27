"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostExpiredError
    target = HostTarget()
