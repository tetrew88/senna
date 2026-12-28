"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileTagsEvents.secretKeyFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTagsUpdated
    target = SecretKeyFileTarget()
