"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCloneSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSennaHost
    target = SennaHostTarget()
