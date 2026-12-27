"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerTagsEvents.networkServerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerTagsUpdated
    target = NetworkServerTarget()
