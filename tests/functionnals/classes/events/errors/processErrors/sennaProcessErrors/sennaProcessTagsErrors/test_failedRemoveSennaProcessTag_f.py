"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedRemoveSennaProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSennaProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSennaProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSennaProcessTag
    target = SennaProcessTarget()
