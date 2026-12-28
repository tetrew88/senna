"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileMetadataEvents.secretKeyFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileSourceNameUpdated
    target = SecretKeyFileTarget()
