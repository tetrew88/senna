"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedInspectSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSennaHost
    target = SennaHostTarget()
