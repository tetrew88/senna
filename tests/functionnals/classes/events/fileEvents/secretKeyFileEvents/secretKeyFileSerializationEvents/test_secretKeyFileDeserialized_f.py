"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileDeserialized
    target = SecretKeyFileTarget()
