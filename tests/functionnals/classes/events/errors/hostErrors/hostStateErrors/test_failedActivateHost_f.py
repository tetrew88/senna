"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedActivateHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateHost
    target = HostTarget()
