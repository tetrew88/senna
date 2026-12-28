"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessPriorityError
    target = SennaProcessTarget()
