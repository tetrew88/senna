"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyLifeCycleError
    target = SecretKeyTarget()
