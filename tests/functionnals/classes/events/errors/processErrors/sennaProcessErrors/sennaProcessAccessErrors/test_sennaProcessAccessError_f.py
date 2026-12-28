"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.sennaProcessAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessAccessError
    target = SennaProcessTarget()
