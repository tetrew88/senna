"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyMetadataEvent
    target = SecretKeyTarget()
