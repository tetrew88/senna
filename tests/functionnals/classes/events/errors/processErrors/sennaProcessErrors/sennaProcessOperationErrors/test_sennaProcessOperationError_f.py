"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessOperationError
    target = SennaProcessTarget()
