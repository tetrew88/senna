"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileLifeCycleError
    target = SecretKeyFileTarget()
