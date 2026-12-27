"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.failedInspectHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectHost
    target = HostTarget()
