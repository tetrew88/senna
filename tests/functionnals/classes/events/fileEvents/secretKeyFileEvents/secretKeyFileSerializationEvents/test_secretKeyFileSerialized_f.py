"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileSerialized
    target = SecretKeyFileTarget()
