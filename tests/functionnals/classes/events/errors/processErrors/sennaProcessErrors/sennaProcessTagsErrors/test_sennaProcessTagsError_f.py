"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.sennaProcessTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTagsError
    target = SennaProcessTarget()
