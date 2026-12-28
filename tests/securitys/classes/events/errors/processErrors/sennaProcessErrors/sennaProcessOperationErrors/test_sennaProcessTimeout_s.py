"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessTimeout import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTimeout_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTimeout

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTimeout
    target = SennaProcessTarget()
