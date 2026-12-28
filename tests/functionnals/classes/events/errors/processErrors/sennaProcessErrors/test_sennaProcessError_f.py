"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessError
    target = SennaProcessTarget()
