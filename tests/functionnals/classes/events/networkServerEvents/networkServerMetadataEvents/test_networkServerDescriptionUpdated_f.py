"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerDescriptionUpdated
    target = NetworkServerTarget()
