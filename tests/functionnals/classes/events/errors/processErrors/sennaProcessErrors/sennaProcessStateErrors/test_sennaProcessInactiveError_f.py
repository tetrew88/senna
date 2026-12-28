"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessInactiveError
    target = SennaProcessTarget()
