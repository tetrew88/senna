"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedCheckSennaHostConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaHostConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaHostConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaHostConformity
    target = SennaHostTarget()
