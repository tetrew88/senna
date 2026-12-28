"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessActiveError
    target = SennaProcessTarget()
