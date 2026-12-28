"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessPriorityError
    target = SennaProcessTarget()
