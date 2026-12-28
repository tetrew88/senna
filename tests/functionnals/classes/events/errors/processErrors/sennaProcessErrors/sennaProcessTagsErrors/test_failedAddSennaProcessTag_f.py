"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedAddSennaProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSennaProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSennaProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSennaProcessTag
    target = SennaProcessTarget()
