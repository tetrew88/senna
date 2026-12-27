"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCreateHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateHost
    target = HostTarget()
