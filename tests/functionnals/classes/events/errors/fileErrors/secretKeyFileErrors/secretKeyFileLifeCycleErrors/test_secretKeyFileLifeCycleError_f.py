"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileLifeCycleError
    target = SecretKeyFileTarget()
