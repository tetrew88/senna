"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCloneHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneHost
    target = HostTarget()
