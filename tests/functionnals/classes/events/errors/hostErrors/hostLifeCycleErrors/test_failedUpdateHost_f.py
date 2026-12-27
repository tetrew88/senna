"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHost
    target = HostTarget()
