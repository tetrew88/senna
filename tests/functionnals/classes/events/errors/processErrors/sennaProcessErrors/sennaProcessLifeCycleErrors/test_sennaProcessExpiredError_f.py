"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.sennaProcessExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessExpiredError
    target = SennaProcessTarget()
