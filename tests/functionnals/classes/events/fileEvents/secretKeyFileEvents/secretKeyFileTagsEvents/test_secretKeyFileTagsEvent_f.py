"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTagsEvent
    target = SecretKeyFileTarget()
