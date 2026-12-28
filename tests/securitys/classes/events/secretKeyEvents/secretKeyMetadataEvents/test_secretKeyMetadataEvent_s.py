"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyMetadataEvents.secretKeyMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyMetadataEvent
    target = SecretKeyTarget()
