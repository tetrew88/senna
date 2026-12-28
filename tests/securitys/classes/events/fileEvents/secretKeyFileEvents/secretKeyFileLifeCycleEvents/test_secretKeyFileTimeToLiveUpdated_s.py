"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTimeToLiveUpdated
    target = SecretKeyFileTarget()
