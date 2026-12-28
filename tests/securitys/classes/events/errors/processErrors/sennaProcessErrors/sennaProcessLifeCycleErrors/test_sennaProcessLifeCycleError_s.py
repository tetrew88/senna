"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.sennaProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessLifeCycleError
    target = SennaProcessTarget()
