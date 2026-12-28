"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileMetadataEvent
    target = SecretKeyFileTarget()
