"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.sennaProcessActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessActiveError
    target = SennaProcessTarget()
