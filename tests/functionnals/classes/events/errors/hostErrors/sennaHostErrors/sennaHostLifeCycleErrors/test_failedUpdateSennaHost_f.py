"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHost
    target = SennaHostTarget()
