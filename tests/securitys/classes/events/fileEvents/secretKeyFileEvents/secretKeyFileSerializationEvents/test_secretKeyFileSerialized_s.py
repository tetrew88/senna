"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileSerialized
    target = SecretKeyFileTarget()
