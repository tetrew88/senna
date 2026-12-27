"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedInitializeHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeHost
    target = HostTarget()
