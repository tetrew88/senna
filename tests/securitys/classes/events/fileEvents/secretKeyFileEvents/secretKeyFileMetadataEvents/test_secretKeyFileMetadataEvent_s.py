"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileMetadataEvent
    target = SecretKeyFileTarget()
