"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCreateSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSennaHost
    target = SennaHostTarget()
