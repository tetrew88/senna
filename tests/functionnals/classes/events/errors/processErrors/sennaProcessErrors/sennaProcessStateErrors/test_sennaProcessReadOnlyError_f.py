"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessReadOnlyError
    target = SennaProcessTarget()
