"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileSourceNameUpdated
    target = ConfigFileTarget()
