"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessLockedError
    target = SennaProcessTarget()
