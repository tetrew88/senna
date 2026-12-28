"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyLifeCycleError
    target = SecretKeyTarget()
