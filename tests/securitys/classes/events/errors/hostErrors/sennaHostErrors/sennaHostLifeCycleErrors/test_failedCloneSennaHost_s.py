"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCloneSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSennaHost
    target = SennaHostTarget()
