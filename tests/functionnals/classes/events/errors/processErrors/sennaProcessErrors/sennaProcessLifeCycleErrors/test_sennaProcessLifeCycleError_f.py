"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.sennaProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessLifeCycleError
    target = SennaProcessTarget()
