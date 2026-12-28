"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTimeToLiveUpdated
    target = SecretKeyFileTarget()
