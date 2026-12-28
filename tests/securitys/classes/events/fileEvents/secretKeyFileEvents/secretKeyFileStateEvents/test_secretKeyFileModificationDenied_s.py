"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileModificationDenied
    target = SecretKeyFileTarget()
