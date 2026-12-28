"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileProtected import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileProtected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileProtected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileProtected
    target = SecretKeyFileTarget()
