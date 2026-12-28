"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessUnlockedError
    target = SennaProcessTarget()
