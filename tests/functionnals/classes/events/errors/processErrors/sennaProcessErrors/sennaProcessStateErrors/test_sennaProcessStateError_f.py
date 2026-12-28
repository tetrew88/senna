"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessStateError
    target = SennaProcessTarget()
